<script lang="ts">
	import { apiSend } from '#lib/api';

	let name = $state('');
	let email = $state('');
	let subject = $state('');
	let message = $state('');
	let status = $state('');
	let error = $state('');

	async function submit(event: Event) {
		event.preventDefault();
		error = '';
		status = '';
		try {
			await apiSend('/contact', 'POST', { name, email, subject, message });
			status = 'Message received. We will get back to you soon.';
			name = email = subject = message = '';
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to send the message.';
		}
	}
</script>

<section class="page grid gap-8 md:grid-cols-2">
	<div>
		<p class="eyebrow">Contact</p>
		<h1 class="mt-4 text-5xl">Talk with CAMDEEP</h1>
		<p class="lede">Ask about school partnerships, trainer visits, or the CAMDEEP curriculum.</p>
		<div class="card mt-8 space-y-2 p-6">
			<p>Lahore, Pakistan</p>
			<p>+92 316 8494258</p>
			<p>info@camdeep.edu</p>
		</div>
	</div>
	<form class="card space-y-4 p-6" onsubmit={submit}>
		<input class="field" placeholder="Name" bind:value={name} required />
		<input class="field" placeholder="Email" type="email" bind:value={email} required />
		<input class="field" placeholder="Subject" bind:value={subject} required />
		<textarea class="field min-h-32" placeholder="Message" bind:value={message} required></textarea>
		<button class="btn btn-primary">Send message</button>
		{#if status}<p class="text-green-700">{status}</p>{/if}
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
</section>
