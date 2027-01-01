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

<section class="mx-auto grid max-w-5xl gap-10 px-4 py-16 md:grid-cols-2">
	<div>
		<h1 class="text-5xl">Contact</h1>
		<p class="mt-4 text-navy/70">Ask about school partnerships, trainer visits, or the CAMDEEP curriculum.</p>
		<p class="mt-6">Lahore, Pakistan</p>
		<p>+92 316 8494258</p>
		<p>info@camdeep.edu</p>
	</div>
	<form class="space-y-4 rounded-2xl border border-navy/10 bg-white p-6" onsubmit={submit}>
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Name" bind:value={name} required />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Email" type="email" bind:value={email} required />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Subject" bind:value={subject} required />
		<textarea class="min-h-32 w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Message" bind:value={message} required></textarea>
		<button class="rounded-full bg-blue px-5 py-3 font-semibold text-white">Send message</button>
		{#if status}<p class="text-green-700">{status}</p>{/if}
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
</section>
