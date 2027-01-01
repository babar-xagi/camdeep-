<script lang="ts">
	import { register } from '#lib/auth';

	let username = $state('');
	let email = $state('');
	let first_name = $state('');
	let last_name = $state('');
	let password = $state('');
	let error = $state('');

	async function submit(event: Event) {
		event.preventDefault();
		error = '';
		try {
			await register({ username, email, first_name, last_name, password, role: 'student' });
			window.location.href = '/profile';
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to register.';
		}
	}
</script>

<section class="mx-auto max-w-md px-4 py-16">
	<h1 class="text-4xl">Create an account</h1>
	<form class="mt-8 space-y-4 rounded-2xl border border-navy/10 bg-white p-6" onsubmit={submit}>
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Username" bind:value={username} required />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Email" type="email" bind:value={email} required />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="First name" bind:value={first_name} />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Last name" bind:value={last_name} />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Password" type="password" bind:value={password} required />
		<button class="w-full rounded-full bg-blue px-5 py-3 font-semibold text-white">Join CAMDEEP</button>
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
</section>
