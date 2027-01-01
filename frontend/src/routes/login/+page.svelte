<script lang="ts">
	import { login } from '#lib/auth';

	let username = $state('');
	let password = $state('');
	let error = $state('');

	async function submit(event: Event) {
		event.preventDefault();
		error = '';
		try {
			await login(username, password);
			window.location.href = '/profile';
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to log in.';
		}
	}
</script>

<section class="mx-auto max-w-md px-4 py-16">
	<h1 class="text-4xl">Log in</h1>
	<form class="mt-8 space-y-4 rounded-2xl border border-navy/10 bg-white p-6" onsubmit={submit}>
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Username" bind:value={username} required />
		<input class="w-full rounded-xl border border-navy/15 px-4 py-3" placeholder="Password" type="password" bind:value={password} required />
		<button class="w-full rounded-full bg-blue px-5 py-3 font-semibold text-white">Log in</button>
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
	<p class="mt-4 text-sm">No account? <a class="font-semibold text-blue" href="/register">Create one</a></p>
</section>
